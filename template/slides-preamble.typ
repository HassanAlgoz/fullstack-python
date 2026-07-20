#import "@preview/touying:0.7.4": *
#import "/template/theme.typ": *

#let lesson-deck(
  title: [],
  subtitle: none,
  author: none,
  institution: none,
  date: datetime.today(),
  body,
) = {
  deck-rtl.update(true)
  show: university-theme.with(
    rtl: true,
    config-colors(
      primary: primary-color,
      secondary: secondary-color,
      tertiary: tertiary-color,
      neutral-darkest: text-color,
    ),
    config-info(
      title: title,
      subtitle: subtitle,
      author: author,
      institution: institution,
      date: date,
    ),
    config-methods(
      init: (self: none, body) => {
        {
          set text(
            lang: "ar",
            dir: rtl,
            font: arabic-font,
            fill: self.colors.neutral-darkest,
            size: arabic-body-size,
          )
          set par(justify: true, leading: 0.65em)
          set align(top + right)
          show heading: set text(fill: self.colors.primary)
          show heading: set align(right)
          show link: set text(fill: link-color)
          show link: underline
          show raw: set text(dir: ltr, lang: "en", font: code-font, size: 0.72em)
          show raw.where(block: true): set block(
            fill: luma(96%),
            inset: 8pt,
            radius: 4pt,
            width: 100%,
          )
          show table: set text(0.78em)
          body
        }
      },
      alert: utils.alert-with-primary-color,
    ),
    config-store(rtl: true),
  )

  set heading(numbering: "1.")

  title-slide()
  body
}
