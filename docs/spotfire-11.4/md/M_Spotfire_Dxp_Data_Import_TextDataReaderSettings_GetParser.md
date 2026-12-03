# TextDataReaderSettingsGetParser Method

| TextDataReaderSettingsGetParser Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the parser that will be used to parse

            this column. If none has been set,Nonewill be returned.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TextDataReaderSettings Class](T_Spotfire_Dxp_Data_Import_TextDataReaderSettings.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)