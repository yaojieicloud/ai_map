# DataTransformationConnectionTransformationExecutor Delegate

| DataTransformationConnectionTransformationExecutor Delegate | Spotfire 15.1 API Reference |
| --- | --- |
A delegate for executing a transformation and returning a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public delegate DataRowReader TransformationExecutor()
```

##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)
## Remarks

---
This delegate is used in the[CreateConnection(DataTransformationConnectionTransformationExecutor)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection.md)or[CreateConnection(DataTransformationConnectionTransformationExecutor, IEnumerableObject)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection_1.md)method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)