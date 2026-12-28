function SkeletonLine({ className = '' }) {
  return <span className={`skeleton-line ${className}`} aria-hidden="true" />
}

function SkeletonCard({ className = '' }) {
  return (
    <article className={`skeleton-card ${className}`} aria-hidden="true">
      <SkeletonLine className="skeleton-line--meta" />
      <SkeletonLine className="skeleton-line--title" />
      <SkeletonLine />
      <SkeletonLine className="skeleton-line--short" />
    </article>
  )
}

export default function PageSkeleton() {
  return (
    <div className="page-skeleton" role="status" aria-label="Cargando portfolio">
      <span className="sr-only">Cargando portfolio…</span>
      <header className="navbar skeleton-navbar" aria-hidden="true">
        <SkeletonLine className="skeleton-line--logo" />
        <SkeletonLine className="skeleton-line--navigation" />
      </header>
      <main>
        <section className="hero skeleton-hero" aria-hidden="true">
          <div className="container hero-content">
            <div className="hero-heading">
              <SkeletonLine className="skeleton-line--eyebrow" />
              <SkeletonLine className="skeleton-line--heading" />
              <SkeletonLine className="skeleton-line--subtitle" />
            </div>
            <div className="hero-board">
              <SkeletonCard className="skeleton-card--about" />
              <SkeletonCard />
              <SkeletonCard />
            </div>
          </div>
        </section>
        <section className="section skeleton-projects" aria-hidden="true">
          <div className="container">
            <SkeletonLine className="skeleton-line--eyebrow" />
            <SkeletonLine className="skeleton-line--section-title" />
            <div className="skeleton-project-controls">
              <SkeletonLine className="skeleton-line--search" />
              <SkeletonLine className="skeleton-line--filters" />
            </div>
            <div className="projects-grid">
              <SkeletonCard className="skeleton-project-card" />
              <SkeletonCard className="skeleton-project-card" />
              <SkeletonCard className="skeleton-project-card" />
            </div>
          </div>
        </section>
        <section className="section section--contact skeleton-contact" aria-hidden="true">
          <div className="container">
            <SkeletonLine className="skeleton-line--eyebrow" />
            <SkeletonLine className="skeleton-line--section-title" />
            <SkeletonLine className="skeleton-line--lead" />
            <SkeletonLine className="skeleton-line--email" />
            <div className="skeleton-socials">
              <SkeletonLine />
              <SkeletonLine />
              <SkeletonLine />
              <SkeletonLine />
            </div>
          </div>
        </section>
      </main>
      <footer className="footer skeleton-footer" aria-hidden="true">
        <SkeletonLine />
      </footer>
    </div>
  )
}
