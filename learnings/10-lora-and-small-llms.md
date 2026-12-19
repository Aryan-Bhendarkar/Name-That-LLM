# 10 · LoRA (fine-tuning big models cheaply)
Retraining every weight of a big model needs lots of memory. **LoRA** freezes the big model and trains tiny add-on matrices (like sticky notes on a textbook). Far less GPU memory, so a bigger model fits on a Kaggle GPU. **Quantization** (storing numbers with fewer bits, e.g. 4-bit) shrinks memory further.
