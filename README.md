---------------  **RIVERBERO A FDN**    -------------------- Andrea Gaio MIS25



Questo progetto è un FDN implementato in gen di Max, incapsulato in una patch RNBO, ed esportato come plug-in audio .vst3 per essere usato su una qualsiasi DAW.

Il riverbero ha 3 diverse modalità che cambiano il comportamento dei filtri posti in cascata al percorso di feedback.

Il progetto è stato ricreato in python per estrapolare il grafico di risposta all’impulso con diversi parametri e per confrontare T60 pratici e teorici esposti in FDN documentation.pdf



---------------  **PARAMETRI**  -------------------------------------------------



**Size** 		 = Determina la grandezza della stanza simulata

**Feedback**	 = Determina la riflessione delle pareti

**Width**\*		 = Determina l'apertura stereofonica

**Bright\_Mode**\*	 = Determina la modalità dei filtri (Normal, Clamp, Glide)

**Brightness** 	 = Determina l'assorbimento spettrale delle pareti

**Bright\_treshold**\* = Determina la soglia di attivazione in Clamp e Glide

**Bright\_time**\*     = Determina il tempo di attivazione di Clamp e Glide

**Mix**              = Determina la quantità di ambiente nel mix finale



---------------  **MODALITÀ**  -------------------------------------------------



• **Normal**

In questa modalità il parametro brightness controlla perfettamente il cutoff dei filtri.

I parametri time e treshold sono superflui e non variano il timbro del plugin.



• **Clamp**

Generalmente anche in questa modalità il parametro di brightness è quello impostato dall’utente.

Quando però il volume dell’audio in ingresso supera la soglia dettata dal parametro treshold, il parametro brightness viene riportato bruscamente a 0, per poi tornare normale dopo un tempo in millisecondi impostato nel parametro time.



• **Glide**

I filtri in questa modalità sono tutti completamente chiusi fino a quando l’audio in ingresso supera la soglia impostata nel valore di treshold, a quel punto il cutoff arriva al parametro di brightness impostato, in un tempo in millisecondi dettato dal parametro time.



---------------------------------------------------------------------------

\* I parametri con l'asterisco non sono presenti nella versione .py per mancanza di utilità nel calcolo del t60.

Nel codice python la modalità è fissa su Normal e nel mix conclusivo non è presente il segnale dry per analizzare solo la coda ambientale

