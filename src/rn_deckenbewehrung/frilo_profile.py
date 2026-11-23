"""File-bound calibration from the supplied FRILO total-result plans.

This is NOT a universal ASF dialect profile. Direction 1 = horizontal X,
direction 2 = vertical Y in the supplied plans; maxima and locations were
compared on pages 3 and 5. Never reuse for another file by version alone.
"""
from .alignment import ResultMapping
from .model import ValidationError

REFERENCE_SHA256='593a63988bba6d46f1558c1c55fc1a925d0ee475bdc397655eb95a7664fd1522'
REFERENCE_QR3=(1.,0.,0.,0.,0.,90.,0.,90.,25.,35.,25.,35.)


def reference_mapping(model):
    if model.digest!=REFERENCE_SHA256 or model.qr3!=[REFERENCE_QR3]:
        raise ValidationError('Für diese ASF-Datei ist kein geprüftes FRILO-Referenzprofil hinterlegt')
    return ResultMapping((3,4,0,1),1.,REFERENCE_QR3,
        'FRILO 4.2027.0.372; gelieferte Gesamt-Ergebnispläne S.3/S.5; Abgleich Maxima und Lage, 20.11.2026',0.)
