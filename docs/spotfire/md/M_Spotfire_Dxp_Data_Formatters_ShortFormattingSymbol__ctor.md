# ShortFormattingSymbol Constructor

| ShortFormattingSymbol Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)class with the
            specified symbol substituting a power of 10, specified by exponent.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ShortFormattingSymbol( string symbol, int exponent )
```

##### Parameters
symbolType:SystemStringThe substituting symbol string. May not be a digit or any of '{}'.exponentType:SystemInt32The substituted power of 10.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifsymbolisnull. |
| ArgumentException | Thrown ifsymbolis empty or contains an invalid character. |
| ArgumentOutOfRangeException | Thrown ifexponentis outside the range [-324, 308]. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ShortFormattingSymbol Class](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)