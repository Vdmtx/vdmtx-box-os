local mp = require 'mp'
local active = nil
local generation = 0
local function cancel()
    generation = generation + 1
    if active then mp.abort_async_command(active); active = nil end
end
local function lookup(force)
    local path = mp.get_property('path', '')
    if path == '' or path:find('://', 1, true) then return end
    if not force then
        for _, t in ipairs(mp.get_property_native('track-list', {})) do
            if t.type == 'sub' then return end
        end
    end
    cancel()
    local gen = generation
    mp.osd_message('Buscando legenda...', 2)
    active = mp.command_native_async({name='subprocess', playback_only=true,
        capture_stdout=true, capture_stderr=true,
        args={'/usr/bin/python3','/opt/boxos/subtitle.py',path}},
        function(ok, result, err)
            if gen ~= generation then return end
            active = nil
            if mp.get_property('path', '') ~= path then return end
            if ok and result and result.status == 0 then
                local p = (result.stdout or ''):gsub('%s+$','')
                if p ~= '' then mp.commandv('sub-add',p,'select'); mp.osd_message('Legenda carregada',2); return end
            end
            mp.osd_message('Legenda nao encontrada / provedor indisponivel',3)
        end)
end
mp.register_event('file-loaded', function() lookup(false) end)
mp.register_event('end-file', cancel)
mp.add_key_binding('b', 'boxos-subtitles', function() lookup(true) end)
