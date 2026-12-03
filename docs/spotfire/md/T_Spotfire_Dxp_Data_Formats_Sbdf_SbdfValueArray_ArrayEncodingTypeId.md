# SbdfValueArrayArrayEncodingTypeId Enumeration

| SbdfValueArrayArrayEncodingTypeId Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Defines the different array encodings.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum ArrayEncodingTypeId
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | PlainArrayEncodingTypeId | 1 | Defines the plain array encoding. Arrays of this type are encoded as a normal array (i.e. no encoding). |
|   | RunLengthEncodingTypeId | 2 | Defines the run length encoding. Arrays of this type are encoded as a list with the number of occurrences followed by the data. |
|   | BitArrayEncodingTypeId | 3 | Defines the packed bit array encoding. Arrays of this type are encoded as packed bit arrays. Only arrays of type bool are supported. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)