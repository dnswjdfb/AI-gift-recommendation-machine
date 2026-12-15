import GiftCard from './GiftCard';

export default function FavoritesScreen({ items, onFavorite, onCard, onStart }) {
  return (
    <div className="container results">
      <header className="results__head">
        <div>
          <h1 className="title">보관함</h1>
          <p className="lead">{items.length ? `담아 둔 선물 ${items.length}개` : '아직 담아 둔 선물이 없어요.'}</p>
        </div>
      </header>
      {items.length === 0 ? (
        <div className="empty">
          <p>추천 결과에서 ‘담기’를 누르면 여기에 모여요.</p>
          <button type="button" className="btn btn--primary" onClick={onStart}>
            선물 고르러 가기
          </button>
        </div>
      ) : (
        <div className="gifts">
          {items.map((item, i) => (
            <GiftCard key={item.id} item={item} index={i} onCard={onCard} onRemove={onFavorite} />
          ))}
        </div>
      )}
    </div>
  );
}
