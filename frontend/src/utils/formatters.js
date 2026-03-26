const currencyFormatter = new Intl.NumberFormat("pt-BR", {
  style: "currency",
  currency: "BRL",
  maximumFractionDigits: 2,
});

const compactFormatter = new Intl.NumberFormat("pt-BR", {
  notation: "compact",
  maximumFractionDigits: 1,
});

const dateFormatter = new Intl.DateTimeFormat("pt-BR", {
  day: "2-digit",
  month: "short",
});

export function formatCurrency(value = 0) {
  return currencyFormatter.format(Number(value || 0));
}

export function formatCompact(value = 0) {
  return compactFormatter.format(Number(value || 0));
}

export function formatDateShort(value) {
  if (!value) return "-";
  return dateFormatter.format(new Date(value));
}
