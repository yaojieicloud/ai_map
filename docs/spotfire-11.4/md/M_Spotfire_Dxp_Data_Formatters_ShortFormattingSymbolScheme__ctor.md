# ShortFormattingSymbolScheme Constructor

| ShortFormattingSymbolScheme Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[ShortFormattingSymbolScheme](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbolScheme.md)class with the specified name
            and a copy of the[ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)list.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ShortFormattingSymbolScheme( string name, IList<ShortFormattingSymbol> symbols )
```

##### Parameters
nameType:SystemStringThe name for the new[ShortFormattingSymbolScheme](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbolScheme.md).symbolsType:System.Collections.GenericIList[ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)The[ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)list to include a copy of.
            May not contain any duplicate symbols or exponents.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifnameisnull. |
| ArgumentException | Thrown ifnameis empty. |
| ArgumentNullException | Thrown ifsymbolsisnull. |
| ArgumentException | Thrown ifsymbolsis empty or contains any duplicate symbols or exponents. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShortFormattingSymbolScheme Class](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbolScheme.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)