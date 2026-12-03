# DataValueCreate Method (DataType)

| DataValueCreate Method (DataType) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a DataValue instance of a given data type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)