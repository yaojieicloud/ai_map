# TextDataReaderSettingsGetParser Method

| TextDataReaderSettingsGetParser Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the parser that will be used to parse

            this column. If none has been set,Nonewill be returned.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public NumberStyles GetParser( int column )
```

##### Parameters
columnType:SystemInt32The column to get the parser for.
##### Return Value
Type:NumberStylesA specifiedNumberStylesobject,

            orNone.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)