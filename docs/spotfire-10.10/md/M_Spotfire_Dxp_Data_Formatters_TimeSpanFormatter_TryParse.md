# TimeSpanFormatterTryParse Method

| TimeSpanFormatterTryParse Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Converts a string representation to a TimeSpan value. A return value indicates

            whether the conversion succeeded or failed.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public override bool TryParse( string str, out Object result )
```

##### Parameters
strType:SystemStringThe string to convert.resultType:SystemObjectThe TimeSpan value that is the result of the conversion.
##### Return Value
Type:Booleantrue ifstrwas converted successfully; otherwise, false.
##### Implements
[IDataFormatterTryParse(String, Object)](M_Spotfire_Dxp_Data_Formatters_IDataFormatter_TryParse.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifstris the null reference. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TimeSpanFormatter Class](T_Spotfire_Dxp_Data_Formatters_TimeSpanFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)