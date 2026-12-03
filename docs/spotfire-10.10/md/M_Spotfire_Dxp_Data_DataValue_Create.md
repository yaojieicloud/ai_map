# DataValueCreate Method (DataType)

| DataValueCreate Method (DataType) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a DataValue instance of a given data type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)