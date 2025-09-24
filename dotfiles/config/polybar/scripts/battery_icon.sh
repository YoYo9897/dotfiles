#!/bin/bash

# Получаем уровень заряда батареи
capacity=$(cat /sys/class/power_supply/BAT*/capacity)

# Выбираем иконку по уровню заряда
if [ "$capacity" -le 25 ]; then
    icon="󰁺"  # very low
elif [ "$capacity" -le 50 ]; then
    icon="󰁼"
elif [ "$capacity" -le 75 ]; then
    icon="󰁾"
elif [ "$capacity" -lt 100 ]; then
    icon="󰂀"
else
    icon="󰁹"  # full
fi

echo "$icon $capacity%"
