# DataTypeTryConvertFromNumeric Method

| DataTypeTryConvertFromNumeric Method | Spotfire 15.1 API Reference |
| --- | --- |
Converts a value from a numeric (double) representation, to the value representation

            defined bydataType.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)