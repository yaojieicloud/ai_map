# SbdfValueArrayArrayEncodingTypeId Enumeration

| SbdfValueArrayArrayEncodingTypeId Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Defines the different array encodings.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)