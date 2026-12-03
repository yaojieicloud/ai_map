# BooleanFormatterFormat Method

| BooleanFormatterFormat Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Converts an object to a string value; no actual conversion is 

            performed.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BooleanFormatter Class](T_Spotfire_Dxp_Data_Formatters_BooleanFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)