import { useParams } from "react-router-dom";

export function DocumentPage() {
  const { id } = useParams<{ id: string }>();

  return (
    <div>
      <h2>Document</h2>
      <p className="placeholder-hint">
        Fetch document <code>{id}</code> from{" "}
        <code>GET /documents/{"{id}"}</code> and render its content
        (sections or chunks).
      </p>
      {/* TODO: Document metadata header */}
      {/* TODO: Sections / chunks content */}
    </div>
  );
}
