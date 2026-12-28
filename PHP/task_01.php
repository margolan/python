<?php



function printBanner($title, ?string $symbol = '=')
{
  $symbol = $symbol ?? '=';
  $symbol = mb_strlen($symbol) === 0 ? '=' : $symbol;
  $title = trim($title);
  $title_length = mb_strlen($title);
  $symbol_length = mb_strlen($symbol);
  $border_length = ceil(($title_length + 2) / $symbol_length);
  $left_space = round(($border_length * $symbol_length - $title_length) / 2);

  if ($title_length) {
    echo str_repeat($symbol, $border_length) . "\n";
    echo str_repeat(" ", $left_space) . $title . "\n";
    echo str_repeat($symbol, $border_length) . "\n";
  }
}

printBanner(' A ', null);
