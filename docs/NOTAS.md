# Notas de diseno

Este modulo no entiende las comillas del CSV de verdad: un campo
con una coma dentro sale partido. Es a proposito, porque para eso ya esta el
modulo csv de la libreria estandar; lo que aqui se quiere es leer ficheros
generados en casa sin montar un lector completo.

Como no hay escapado, `problemas()` es la valvula de escape:
antes de escribir se comprueba si algun campo lleva el separador o un salto
de linea y se decide entonces, con la lista de posiciones en la mano.

`con_cabecera()` usa zip(), asi que una fila corta pierde las
claves que le faltan y una larga tira los campos de sobra. Rellenar con vacios
obligaria a decidir que es un hueco legitimo, y eso lo sabe quien tiene los
datos, no el lector.
