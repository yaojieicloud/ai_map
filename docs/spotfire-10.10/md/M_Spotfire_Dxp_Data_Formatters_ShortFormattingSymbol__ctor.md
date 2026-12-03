# ShortFormattingSymbol Constructor

| ShortFormattingSymbol Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)class with the
            specified symbol substituting a power of 10, specified by exponent.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ShortFormattingSymbol Class](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)