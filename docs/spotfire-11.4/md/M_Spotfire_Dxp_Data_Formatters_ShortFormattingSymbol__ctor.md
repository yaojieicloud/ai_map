# ShortFormattingSymbol Constructor

| ShortFormattingSymbol Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[ShortFormattingSymbol](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)class with the
            specified symbol substituting a power of 10, specified by exponent.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShortFormattingSymbol Class](T_Spotfire_Dxp_Data_Formatters_ShortFormattingSymbol.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)