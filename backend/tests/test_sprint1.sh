#!/bin/bash
set -e

echo "=== Teste 1: Health Check ==="
curl -s http://localhost:8000/health | jq .
echo

echo "=== Teste 2: Registro de Usuário (primeira vez deve funcionar) ==="
curl -s -o /tmp/register_out.json -w "%{http_code}" \
  -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{"name": "Bruno", "email": "bruno@test.com", "password": "123456"}'

echo -e "\nResposta:"
cat /tmp/register_out.json | jq .
echo

echo "=== Teste 2b: Registro de Usuário (segunda vez deve falhar) ==="
curl -s -o /tmp/register_dup_out.json -w "%{http_code}" \
  -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{"name": "Bruno", "email": "bruno@test.com", "password": "123456"}'

echo -e "\nResposta esperada: erro de usuário já existente"
cat /tmp/register_dup_out.json | jq .
echo

echo "=== Teste 3: Login ==="
TOKEN=$(curl -s \
  -X POST http://localhost:8000/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=bruno@test.com&password=123456" | jq -r '.access_token')

echo "Token JWT: $TOKEN"
echo

echo "=== Teste 4: Perfil Protegido (/me) ==="
curl -s http://localhost:8000/me \
  -H "Authorization: Bearer $TOKEN" | jq .
echo

echo "=== Teste 5: Segurança sem token (/me) ==="
curl -s -o /tmp/me_no_token.json -w "%{http_code}" http://localhost:8000/me
echo -e "\nResposta esperada: Not authenticated"
cat /tmp/me_no_token.json | jq .
echo

echo "=== TODOS OS TESTES DE SPRINT 1 EXECUTADOS ==="
