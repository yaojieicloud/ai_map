# DataTypeTryConvertFromNumeric Method

| DataTypeTryConvertFromNumeric Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Converts a value from a numeric (double) representation, to the value representation

            defined bydataType.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)