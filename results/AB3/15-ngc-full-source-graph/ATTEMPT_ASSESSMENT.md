# Preserved partial graph build

Completed 288 source-frame encodings before an explicit transport-only interruption. Each completed batch is retained and reused byte-for-byte. Serial CDN reads were CPU-feasible but latency dominated. Resume batches use one asynchronous I/O event loop (four connections), one scientific process and one numerical thread. Node selection, checkpoint, transforms and graph settings are unchanged. No planning outcome influenced this change.
