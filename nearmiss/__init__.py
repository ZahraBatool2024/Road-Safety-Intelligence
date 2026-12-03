"""Near-Miss Analyzer: traffic-safety analytics on top of a pretrained YOLO detector."""
from .config import Config
from .pipeline import analyze_video, AnalysisResult

__all__ = ["Config", "analyze_video", "AnalysisResult"]
__version__ = "1.0.0"
