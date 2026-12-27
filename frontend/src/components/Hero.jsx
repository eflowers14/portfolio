export default function Hero({ profile, skills }) {
  return (
    <section id="inicio" className="hero">
      <div className="hero-pattern" aria-hidden="true" />
      <div className="container hero-content">
        <div className="hero-heading">
          <p className="hero-eyebrow">Ingeniero informático <span>·</span> Portfolio</p>
          <h1 className="hero-name">{profile.name}</h1>
          <p className="hero-title">
            Construyo software claro, honesto y con los datos{' '}
            <span className="accent">protegidos.</span>
          </p>
        </div>

        <div className="hero-board">
          <article id="sobre-mi" className="hero-card hero-card--about">
            <div className="card-meta">
              <span>01 / About me</span>
              <span className="card-index">Perfil</span>
            </div>
            <div className="about-card-content">
              <div>
                <h2>Un poco sobre mí<span className="accent">.</span></h2>
                <p>{profile.summary}</p>
              </div>
              <div className="about-image-wrap">
                <img
                  src={`${import.meta.env.BASE_URL}about-photo.webp`}
                  alt="Retrato de Enrique Alejandro Flores Marín"
                  className="about-image"
                  width="379"
                  height="840"
                  decoding="async"
                  fetchPriority="high"
                />
                <span className="about-image-caption">EF&nbsp; / &nbsp;DEV</span>
              </div>
            </div>
          </article>

          <a href="#proyectos" className="hero-card hero-card--projects">
            <div className="card-meta">
              <span>02 / Selected work</span>
              <span className="card-arrow" aria-hidden="true">↗</span>
            </div>
            <div className="project-card-content">
              <p className="card-kicker">Ideas hechas realidad</p>
              <h2>Proyectos<span className="accent">.</span></h2>
              <span className="card-link">Explorar mi trabajo <span aria-hidden="true">↗</span></span>
            </div>
            <div className="project-orbit" aria-hidden="true">
              <span />
              <span />
              <span />
            </div>
          </a>

          <article id="habilidades" className="hero-card hero-card--skills">
            <div className="card-meta">
              <span>03 / Toolkit</span>
              <span className="card-index">Stack</span>
            </div>
            <div className="skills-card-content">
              <h2>Habilidades<span className="accent">.</span></h2>
              <div className="hero-skills">
                {skills.map((group) => (
                  <div className="hero-skill-group" key={group.category}>
                    <h3>{group.category}</h3>
                    <div className="skill-tags">
                      {group.items.map((skill) => (
                        <span className="skill-tag" key={skill}>{skill}</span>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>
  )
}
