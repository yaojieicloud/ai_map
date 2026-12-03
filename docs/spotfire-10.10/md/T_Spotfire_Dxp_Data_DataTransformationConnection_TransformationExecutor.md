# DataTransformationConnectionTransformationExecutor Delegate

| DataTransformationConnectionTransformationExecutor Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A delegate for executing a transformation and returning a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)