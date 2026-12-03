# DataValueCreate Method (DataType, Object)

| DataValueCreate Method (DataType, Object) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a DataValue instance of a given data type and with a provided initial value.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataValue Create( DataType dataType, Object initialValue )
```

##### Parameters
dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)A non-null DataType instance.initialValueType:SystemObjectThe value. If null, the initial value will be null.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue.md)A new DataValue instance.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidCastException | If the initial value is non-null and does not match the data type. |
| ArgumentNullException | If the data type is null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)