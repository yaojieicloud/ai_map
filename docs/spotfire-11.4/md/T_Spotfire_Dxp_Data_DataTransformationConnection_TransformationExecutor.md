# DataTransformationConnectionTransformationExecutor Delegate

| DataTransformationConnectionTransformationExecutor Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
A delegate for executing a transformation and returning a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)