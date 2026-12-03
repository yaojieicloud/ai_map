# SbdfValueArrayArrayEncodingTypeId Enumeration

| SbdfValueArrayArrayEncodingTypeId Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines the different array encodings.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)