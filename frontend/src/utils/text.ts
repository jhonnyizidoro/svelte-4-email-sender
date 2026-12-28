export const stripHTML = (html: string, maxLength = 50) => {
  const clean = html.replace(/<[^>]*>/g, "");
  return textIntro(clean, maxLength);
  if (clean.length <= maxLength - 3) return clean;
  return `${clean.slice(0, maxLength - 3)}...`;
};

export const textIntro = (text: string, maxLength = 50) => {
  if (text.length <= maxLength - 3) return text;
  return `${text.slice(0, maxLength - 3)}...`;
};
