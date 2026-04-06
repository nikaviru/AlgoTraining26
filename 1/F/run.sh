#!/bin/bash
# Запуск: ./run.sh [номер_теста]

prog="t.py"

if [ $# -eq 1 ]; then
    # Запускаем только указанный тест
    n=$1
    infile="t${n}.txt"
    if [ -f "$infile" ]; then
        echo ">>> Тест $n"
        python "$prog" < "$infile"
    else
        echo "Файл $infile не найден"
    fi
else
    # Проходим по всем тестам t*.txt
    for infile in t*.txt; do
        echo ">>> Тест ${infile}"
        python "$prog" < "$infile"
        echo
    done
fi
