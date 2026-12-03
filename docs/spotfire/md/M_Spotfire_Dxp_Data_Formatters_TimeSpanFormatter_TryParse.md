# TimeSpanFormatterTryParse Method

| TimeSpanFormatterTryParse Method | Spotfire 15.1 API Reference |
| --- | --- |
Converts a string representation to a TimeSpan value. A return value indicates

            whether the conversion succeeded or failed.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TimeSpanFormatter Class](T_Spotfire_Dxp_Data_Formatters_TimeSpanFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)