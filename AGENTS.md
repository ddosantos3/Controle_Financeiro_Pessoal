# AGENTS.md

## Proposito
Este projeto segue um padrao de entrega profissional. Qualquer mudanca deve priorizar qualidade, seguranca, manutencao e experiencia premium.

## Diretrizes Globais
- Responder em portugues do Brasil (ASCII quando possivel).
- Apresentar um plano curto antes de mudancas grandes.
- Priorizar seguranca, legibilidade, baixo acoplamento, observabilidade, testabilidade e manutencao futura.
- Nao adicionar dependencias sem justificar custo, risco, beneficio e alternativa.
- README.md e contrato vivo do projeto e deve refletir o codigo.
- Pensar em producao desde o inicio, mesmo na primeira versao.

## Pilares de Qualidade
- Frontend: UI premium, responsiva, com hierarquia visual forte e motion sutil.
- Backend: API organizada, separacao de camadas, validacao e erros consistentes.
- Dados: modelagem clara, integridade, migracoes e consultas previsiveis.
- Seguranca: validacao rigorosa, protecao de dados, e boas praticas de auth.
- Observabilidade: logs uteis, endpoints de saude, e diagnostico simples.
- QA: testes minimos das partes criticas e criterios de aceite claros.
- DevOps/Plataforma: ambiente previsivel, .env.example, e base pronta para deploy.

## Processo de Entrega
1. Entendimento da demanda e requisitos.
2. Arquitetura proposta e frentes de trabalho.
3. Stack e estrutura de pastas definidas.
4. Implementacao em camadas com testes e validacoes.
5. Revisao de riscos, gaps e trade-offs.
6. Atualizacao de documentacao e README.
7. Sugestao de commit semantico por etapa.

## Organizacao por Frentes
- frontend
- backend
- data
- security
- api_integrations
- platform_devops
- qa_reliability
- observability_performance
- product_design_system

## Regras de Mudanca
- Evitar solucoes improvisadas ou simplorias.
- Nao alterar arquitetura sem registrar impacto no README.md.
- Garantir consistencia visual e contratos de API.
