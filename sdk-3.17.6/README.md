# Compile

## Gravity
g++ -g gravity.cpp -o build/gravity     -I$HOME/omega7_ws/sdk-3.17.6/include     -L$HOME/omega7_ws/sdk-3.17.6/lib/release/lin-x86_64-gcc     -Wl,-rpath=$HOME/omega7_ws/sdk-3.17.6/lib/release/lin-x86_64-gcc     -ldrd -ldhd -lpthread -lm -lusb-1.0

## Hold
g++ -g hold.cpp -o build/hold     -I$HOME/omega7_ws/sdk-3.17.6/include     -L$HOME/omega7_ws/sdk-3.17.6/lib/release/lin-x86_64-gcc     -Wl,-rpath=$HOME/omega7_ws/sdk-3.17.6/lib/release/lin-x86_64-gcc     -ldrd -ldhd -lpthread -lm -lusb-1.0