from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    """Application paths and defaults (infrastructure concern)."""

    project_root: Path
    documents_dir: Path
    output_dir: Path
    test_output_dir: Path
    default_voice: str = "es-ES-AlvaroNeural"

    @classmethod
    def from_project_root(cls, project_root: Path) -> "AppConfig":
        output_dir = project_root / "output"
        return cls(
            project_root=project_root,
            documents_dir=project_root / "documents",
            output_dir=output_dir,
            test_output_dir=output_dir / "test",
        )

    def ensure_directories(self) -> None:
        self.documents_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.test_output_dir.mkdir(parents=True, exist_ok=True)
