export default function ProductCard({ product, rank }) {
  return (
    <div className={rank === 1 ? "card best" : "card"}>
      <div className="card-top">
        <span className="rank">{rank === 1 ? "Best value" : `#${rank}`}</span>
        <span className="score">Value score {product.value_score}</span>
      </div>
      <h3>{product.name}</h3>
      <p className="price">EGP {product.price_egp.toLocaleString("en-US")}</p>

      <div className="chips">
        {product.reasons.map((reason) => (
          <span className="chip" key={reason}>{reason}</span>
        ))}
      </div>

      <ul className="specs">
        {product.specs.map((spec) => (
          <li key={spec.label}><span>{spec.label}</span><span>{spec.value}</span></li>
        ))}
      </ul>

      <p className="review">"{product.review_excerpt}"</p>
      <p className="small">Catalog updated {product.last_updated}</p>
    </div>
  );
}
