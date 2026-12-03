# ParameterType Enumeration

| ParameterType Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
The type of a input or output parameter of a data function.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(67, 0)] public enum ParameterType
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Value | 0 | A single scalar value. This is typically mapped to the value of a property. |
|   | Column | 1 | A list of scalar values. This is typically mapped to a list valued property or a data column. |
|   | Table | 2 | A list of lists of scalar values. This is typically mapped to a data table. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)[Spotfire.Dxp.Data.DataFunctionsInputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md)[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)