# ShortFormattingSymbolScheme Constructor

| ShortFormattingSymbolScheme Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ShortFormattingSymbolScheme](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbolScheme.md)class with the specified name
            and a copy of the[ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)list.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ShortFormattingSymbolScheme Class](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbolScheme.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)