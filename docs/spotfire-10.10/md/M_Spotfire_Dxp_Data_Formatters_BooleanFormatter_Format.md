# BooleanFormatterFormat Method

| BooleanFormatterFormat Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Converts an object to a string value; no actual conversion is 

            performed.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public override string Format( Object obj )
```

##### Parameters
objType:SystemObjectThe object to convert.
##### Return Value
Type:StringA string representation of the boolean value.
##### Implements
[IDataFormatterFormat(Object)](M_Spotfire_Dxp_Data_Formatters_IDataFormatter_Format.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifobjis the null reference. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BooleanFormatter Class](T_Spotfire_Dxp_Data_Formatters_BooleanFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)