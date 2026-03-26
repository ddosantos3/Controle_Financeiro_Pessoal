<template>
  <div class="space-y-6">
    <div class="panel flex flex-col gap-4 rounded-2xl p-5">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <p class="text-sm font-semibold text-text">Filtro de transacoes</p>
          <p class="text-xs text-muted">Refine por periodo, tipo e status</p>
        </div>
        <button
          class="rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
          @click="loadEntries"
        >
          Aplicar filtros
        </button>
      </div>
      <div class="grid gap-3 md:grid-cols-2 xl:grid-cols-6">
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Data inicio</label>
          <input class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" type="date" v-model="filters.start_date" />
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Data fim</label>
          <input class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" type="date" v-model="filters.end_date" />
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Tipo</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.entry_type">
          <option value="">Todos tipos</option>
          <option value="income">Receita</option>
          <option value="expense">Despesa</option>
          <option value="payable">A pagar</option>
          <option value="receivable">A receber</option>
          </select>
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Status</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.status">
          <option value="">Todos status</option>
          <option value="pending">Pendente</option>
          <option value="paid">Pago</option>
          <option value="received">Recebido</option>
          <option value="overdue">Atrasado</option>
          </select>
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Fixas</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.fixed_or_variable">
          <option value="">Fixas e esporadicas</option>
          <option value="fixed">Fixas</option>
          <option value="variable">Esporadicas</option>
          </select>
        </div>
        <div>
          <label class="text-xs uppercase tracking-[0.2em] text-muted">Categoria</label>
          <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="filters.category_id">
          <option value="">Todas categorias</option>
          <option v-for="category in categories" :key="category.id" :value="category.id">{{ category.name }}</option>
          </select>
        </div>
      </div>
    </div>

    <div class="grid gap-6 xl:grid-cols-[1.2fr_1fr]">
      <div class="panel rounded-2xl p-5">
        <div class="flex items-center justify-between">
          <p class="text-sm font-semibold text-text">Lancamentos</p>
          <span class="chip">Real</span>
        </div>

        <div v-if="loading" class="mt-6 text-xs text-muted">Carregando lancamentos...</div>
        <div v-else-if="error" class="mt-6 text-xs text-warning">{{ error }}</div>
        <div v-else class="mt-4 space-y-3">
          <div
            v-for="entry in entries"
            :key="entry.id"
            class="flex flex-wrap items-center justify-between gap-4 rounded-xl border border-stroke/60 bg-ink-700/40 px-4 py-3"
          >
            <div>
              <p class="text-sm text-text">{{ entry.description }}</p>
              <p class="text-xs text-muted">
                {{ entry.category_name || "Sem categoria" }} - {{ formatDateShort(entry.competence_date) }}
              </p>
            </div>
            <div class="text-right">
              <p :class="entry.entry_type === 'income' ? 'text-accent' : 'text-text'" class="text-sm font-semibold">
                {{ formatCurrency(entry.amount) }}
              </p>
              <p class="text-xs text-muted">{{ statusLabel(entry.status) }}</p>
            </div>
            <div class="flex items-center gap-2">
              <button
                class="rounded-lg border border-stroke/60 px-3 py-1 text-xs text-muted hover:border-accent hover:text-accent"
                @click="startEdit(entry)"
              >
                Editar
              </button>
              <button
                class="rounded-lg border border-stroke/60 px-3 py-1 text-xs text-muted hover:border-warning hover:text-warning"
                @click="removeEntry(entry.id)"
              >
                Excluir
              </button>
            </div>
          </div>
          <div v-if="entries.length === 0" class="text-xs text-muted">Nenhum lancamento encontrado.</div>
        </div>
      </div>

      <div class="panel rounded-2xl p-5">
        <div class="flex items-center justify-between">
          <p class="text-sm font-semibold text-text">Nova transacao</p>
          <span class="chip">Cadastro</span>
        </div>
        <form class="mt-4 space-y-3" @submit.prevent="submitEntry">
          <div>
            <label class="text-xs uppercase tracking-[0.2em] text-muted">Descricao</label>
            <input
              class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
              placeholder="Descricao"
              v-model="form.description"
            />
          </div>
          <div class="grid gap-3 md:grid-cols-2">
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Valor</label>
              <input
                class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
                type="number"
                min="0"
                step="0.01"
                placeholder="Valor"
                v-model.number="form.amount"
              />
            </div>
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Tipo</label>
              <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="form.entry_type">
                <option value="income">Receita</option>
                <option value="expense">Despesa</option>
                <option value="payable">A pagar</option>
                <option value="receivable">A receber</option>
              </select>
            </div>
          </div>
          <div class="grid gap-3 md:grid-cols-2">
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Categoria</label>
              <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="form.category_id">
                <option value="">Sem categoria</option>
                <option v-for="category in categories" :key="category.id" :value="category.id">
                  {{ category.name }}
                </option>
              </select>
            </div>
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Recorrencia</label>
              <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="form.fixed_or_variable">
                <option value="fixed">Fixa</option>
                <option value="variable">Esporadica</option>
              </select>
            </div>
          </div>
          <div class="grid gap-3 md:grid-cols-2">
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Status</label>
              <select class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text" v-model="form.status">
                <option value="pending">Pendente</option>
                <option value="paid">Pago</option>
                <option value="received">Recebido</option>
                <option value="overdue">Atrasado</option>
              </select>
            </div>
            <div>
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Data competencia</label>
              <input
                class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
                type="date"
                v-model="form.competence_date"
              />
            </div>
          </div>
          <div class="grid gap-3 md:grid-cols-2">
            <div v-if="requiresDueDate">
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Data vencimento</label>
              <input
                class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
                type="date"
                v-model="form.due_date"
              />
            </div>
            <div v-if="requiresSettledDate">
              <label class="text-xs uppercase tracking-[0.2em] text-muted">Data pagamento/recebimento</label>
              <input
                class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
                type="date"
                v-model="form.settled_date"
              />
            </div>
          </div>
          <div>
            <label class="text-xs uppercase tracking-[0.2em] text-muted">Observacoes</label>
            <textarea
              class="mt-2 w-full rounded-xl bg-ink-700/60 px-3 py-2 text-sm text-text"
              rows="3"
              placeholder="Observacoes"
              v-model="form.notes"
            ></textarea>
          </div>
          <div v-if="formError" class="text-xs text-warning">{{ formError }}</div>
          <button
            class="w-full rounded-xl bg-accent px-4 py-2 text-sm font-semibold text-contrast transition hover:brightness-110"
            type="submit"
          >
            {{ editingId ? "Atualizar transacao" : "Salvar transacao" }}
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, reactive, ref, watch } from "vue";
import { fetchCategories } from "../api/categories";
import { createEntry, deleteEntry, fetchEntries, updateEntry } from "../api/entries";
import { formatCurrency, formatDateShort } from "../utils/formatters";

const entries = ref([]);
const categories = ref([]);
const loading = ref(false);
const error = ref(null);
const formError = ref(null);
const editingId = ref(null);

const filters = reactive({
  start_date: new Date(new Date().setDate(1)).toISOString().slice(0, 10),
  end_date: new Date(new Date().setMonth(new Date().getMonth() + 1, 0)).toISOString().slice(0, 10),
  entry_type: "",
  status: "",
  fixed_or_variable: "",
  category_id: "",
});

const form = reactive({
  description: "",
  amount: null,
  entry_type: "expense",
  category_id: "",
  fixed_or_variable: "variable",
  status: "pending",
  competence_date: new Date().toISOString().slice(0, 10),
  due_date: "",
  settled_date: "",
  notes: "",
});

const requiresDueDate = computed(() => ["payable", "receivable"].includes(form.entry_type));
const requiresSettledDate = computed(() => ["paid", "received"].includes(form.status));

async function loadCategories() {
  try {
    categories.value = await fetchCategories();
  } catch (err) {
    error.value = err instanceof Error ? err.message : "Erro ao carregar categorias";
  }
}

async function loadEntries() {
  loading.value = true;
  error.value = null;
  try {
    const payload = { ...filters };
    const data = await fetchEntries(payload);
    const categoryMap = new Map(categories.value.map((category) => [category.id, category.name]));
    entries.value = data.map((entry) => ({
      ...entry,
      category_name: entry.category_id ? categoryMap.get(entry.category_id) : null,
    }));
  } catch (err) {
    error.value = err instanceof Error ? err.message : "Erro ao buscar lancamentos";
  } finally {
    loading.value = false;
  }
}

function statusLabel(status) {
  const map = {
    pending: "Pendente",
    paid: "Pago",
    received: "Recebido",
    overdue: "Atrasado",
  };
  return map[status] || "Pendente";
}

function resetForm() {
  form.description = "";
  form.amount = null;
  form.entry_type = "expense";
  form.category_id = "";
  form.fixed_or_variable = "variable";
  form.status = "pending";
  form.competence_date = new Date().toISOString().slice(0, 10);
  form.due_date = "";
  form.settled_date = "";
  form.notes = "";
  editingId.value = null;
}

async function submitEntry() {
  formError.value = null;
  if (!form.description || !form.amount) {
    formError.value = "Descricao e valor sao obrigatorios.";
    return;
  }
  if (requiresDueDate.value && !form.due_date) {
    formError.value = "Data de vencimento obrigatoria para contas a pagar/receber.";
    return;
  }

  const payload = {
    description: form.description,
    amount: Number(form.amount),
    entry_type: form.entry_type,
    category_id: form.category_id || null,
    sub_type: null,
    fixed_or_variable: form.fixed_or_variable,
    status: form.status,
    competence_date: form.competence_date,
    due_date: requiresDueDate.value ? form.due_date : null,
    settled_date: requiresSettledDate.value ? form.settled_date || null : null,
    notes: form.notes || null,
  };

  try {
    if (editingId.value) {
      await updateEntry(editingId.value, payload);
    } else {
      await createEntry(payload);
    }
    resetForm();
    await loadEntries();
  } catch (err) {
    formError.value = err instanceof Error ? err.message : "Erro ao salvar transacao";
  }
}

function startEdit(entry) {
  editingId.value = entry.id;
  form.description = entry.description;
  form.amount = Number(entry.amount);
  form.entry_type = entry.entry_type;
  form.category_id = entry.category_id || "";
  form.fixed_or_variable = entry.fixed_or_variable || "variable";
  form.status = entry.status;
  form.competence_date = entry.competence_date;
  form.due_date = entry.due_date || "";
  form.settled_date = entry.settled_date || "";
  form.notes = entry.notes || "";
}

async function removeEntry(entryId) {
  try {
    await deleteEntry(entryId);
    await loadEntries();
  } catch (err) {
    error.value = err instanceof Error ? err.message : "Erro ao remover";
  }
}

onMounted(async () => {
  await loadCategories();
  await loadEntries();
});

watch(
  () => form.entry_type,
  (value) => {
    if (value === "income") form.status = "received";
    if (value === "expense") form.status = "paid";
    if (value === "payable" || value === "receivable") form.status = "pending";
  }
);
</script>

