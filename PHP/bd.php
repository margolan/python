<?php

trim('text'); // Удаляет пробелы с обеих сторон
ltrim('text'); // Удаляет слева 
rtrim('text'); // Удаляет справа
str_repeat('=', 20); // Repeats string n-times

$border = str_repeat("=", 20);
echo $border;
