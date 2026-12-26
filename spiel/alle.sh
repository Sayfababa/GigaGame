for x in faul zufall klug "klug, Schlacht ohne Befehle" "klug und kriegerisch";do timeout 100 node bot.js ${1:-120} "$x" > "o_$x" 2>&1 & done;wait;cat o_*
