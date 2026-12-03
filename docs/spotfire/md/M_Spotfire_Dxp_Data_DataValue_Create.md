# DataValueCreate Method (DataType)

| DataValueCreate Method (DataType) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a DataValue instance of a given data type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataValue Create( DataType dataType )
```

##### Parameters
dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)A non-null DataType instance.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue.md)A new DataValue instance of the given type, initially set to a null value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the data type is the undefined data type. |
| ArgumentNullException | If the data type is null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)