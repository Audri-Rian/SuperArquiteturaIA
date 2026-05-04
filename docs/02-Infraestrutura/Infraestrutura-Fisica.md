# Infraestrutura Física

Checklist de montagem do ambiente físico antes de qualquer configuração de software.

---

## Hardware a Comprar

| Item | Valor | Comprado |
|------|-------|----------|
| Rack físico (prateleiras para notebooks) | R$ 350,00 | - [ ] |
| Switch de rede (mínimo 5 portas) | R$ 80,00 | - [ ] |
| Filtro de linha Clamper | R$ 80,00 | - [ ] |
| Cooler / circulação de ar | R$ 60,00 | - [ ] |
| Cabos de rede Cat5e/Cat6 | R$ 80,00 | - [ ] |
| **Total** | **R$ 650,00** | |

---

## Montagem Física

- [ ] Definir local fixo do rack
- [ ] Montar prateleiras no rack
- [ ] Posicionar PC1, PC2, PC3 nas prateleiras
- [ ] Organizar cabos de energia no filtro de linha Clamper
- [ ] Instalar solução de ventilação/circulação de ar
- [ ] Conectar todos os PCs ao switch via cabo de rede
- [ ] Conectar switch ao roteador

---

## Configuração dos Notebooks (headless)

Notebooks ficam ligados 24h sem monitor ou teclado ativo.

- [ ] Desativar suspensão ao fechar a tampa (cada PC)
- [ ] Desativar suspensão por inatividade (cada PC)
- [ ] Desativar tela após inatividade (cada PC)
- [ ] Configurar para ligar automaticamente após queda de energia (BIOS)
- [ ] Testar boot sem monitor conectado

---

## Rede

- [ ] Definir IPs fixos para cada PC no roteador (DHCP reservation) ou via Netplan
- [ ] Confirmar IPs:
  - PC1 → 192.168.1.21
  - PC2 → 192.168.1.23 (a confirmar)
  - PC3 → 192.168.1.22
- [ ] Testar ping entre todos os PCs
- [ ] Testar SSH do notebook para cada PC

---

## SSH

- [ ] Instalar Ubuntu Server em cada PC
- [ ] Habilitar SSH em cada PC
- [ ] Gerar chave SSH no notebook
- [ ] Copiar chave pública para cada PC (`ssh-copy-id`)
- [ ] Testar acesso SSH sem senha para cada PC
- [ ] Configurar `~/.ssh/config` no notebook com alias para cada PC

---

## Validação Final

- [ ] PC1 acessível via SSH
- [ ] PC2 acessível via SSH
- [ ] PC3 acessível via SSH
- [ ] Todos os PCs se comunicam entre si
- [ ] Notebooks não suspendem com tampa fechada
- [ ] Ventilação funcionando — temperatura estável

---

## Observações

- Ambiente quente exige atenção à temperatura. Monitorar com `sensors` ou `htop` após ligar tudo junto.
- Filtro de linha Clamper protege contra surto — essencial para hardware 24h.
- Só avançar para configuração de software após todos os itens acima marcados.

---

## Próximo passo após este checklist

[[01-Arquitetura/Arquitetura|Arquitetura]] — distribuição de serviços em cada PC.

