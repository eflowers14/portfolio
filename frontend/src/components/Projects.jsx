// Projects.jsx: sección "Proyectos".
// Muestra tarjetas con la imagen, descripción, tecnologías y enlaces.
import { useMemo, useState } from 'react'
import Icon from './icons.jsx'

function getOptimizedImageUrl(imageUrl) {
  if (!imageUrl.includes('/media/projects/') || !/\.png(?:\?.*)?$/i.test(imageUrl)) {
    return null
  }
  return imageUrl.replace(/\.png(?=\?|$)/i, '.webp')
}

export default function Projects({ projects }) {
  const categories = useMemo(
    () => ['Todos', ...new Set(projects.map((project) => project.category).filter(Boolean))],
    [projects],
  )
  const [activeCategory, setActiveCategory] = useState('Todos')
  const [query, setQuery] = useState('')

  const visibleProjects = projects.filter((project) => {
    const matchesCategory =
      activeCategory === 'Todos' || project.category === activeCategory
    const searchable = [
      project.title,
      project.description,
      project.category,
      ...project.technologies,
    ].join(' ').toLowerCase()
    return matchesCategory && searchable.includes(query.trim().toLowerCase())
  })

  return (
    <section id="proyectos" className="section section--dark">
      <div className="container">
        <p className="section-eyebrow">Proyectos</p>
        <h2 className="section-title">Mi trabajo</h2>

        <div className="project-controls" aria-label="Filtros de proyectos">
          <label className="project-search">
            <input
              type="search"
              aria-label="Buscar proyectos"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Nombre, Tecnología o Categoría"
            />
          </label>
          <div className="project-filters">
            {categories.map((category) => (
              <button
                type="button"
                key={category}
                className={`project-filter ${activeCategory === category ? 'project-filter--active' : ''}`}
                onClick={() => setActiveCategory(category)}
                aria-pressed={activeCategory === category}
              >
                {category}
              </button>
            ))}
          </div>
        </div>

        <div className="projects-grid">
          {visibleProjects.map((project) => {
            const optimizedImageUrl = project.image
              ? getOptimizedImageUrl(project.image)
              : null

            return (
              <article key={project.id} className="project-card">
                {project.image ? (
                  <div className="project-image-wrap">
                    <picture className="project-image-picture">
                      {optimizedImageUrl && (
                        <source srcSet={optimizedImageUrl} type="image/webp" />
                      )}
                      <img
                        src={project.image}
                        alt={`Captura de ${project.title}`}
                        className="project-image"
                        loading="lazy"
                        decoding="async"
                      />
                    </picture>
                  </div>
                ) : (
                  <div className="project-image-placeholder">Sin imagen</div>
                )}

                <div className="project-body">
                  <h3 className="project-title">{project.title}</h3>
                  <p className="project-description">{project.description}</p>

                  <div className="project-tech">
                    {project.technologies.map((tech) => (
                      <span key={tech} className="tech-tag">
                        {tech}
                      </span>
                    ))}
                  </div>

                  <div className="project-links">
                    {project.url_github && (
                      <a
                        href={project.url_github}
                        target="_blank"
                        rel="noreferrer"
                        className="btn btn--small btn--dark"
                      >
                        <Icon name="github" />
                        Código
                      </a>
                    )}
                    {project.url_demo && (
                      <a
                        href={project.url_demo}
                        target="_blank"
                        rel="noreferrer"
                        className="btn btn--small btn--primary"
                      >
                        <Icon name="external" />
                        Demo
                      </a>
                    )}
                  </div>
                </div>
              </article>
            )
          })}
        </div>
      </div>
    </section>
  )
}
