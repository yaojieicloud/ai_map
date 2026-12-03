# DataTypeTryConvertFromNumeric Method

| DataTypeTryConvertFromNumeric Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Converts a value from a numeric (double) representation, to the value representation

            defined bydataType.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static bool TryConvertFromNumeric( double numericValue, out Object value, DataType dataType )
```

##### Parameters
numericValueType:SystemDoubleA numeric value.valueType:SystemObjectThe converted value.dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)A data type that determines the type of the converted value.
##### Return Value
Type:Booleantrueif conversion was possible; otherwisefalse.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)