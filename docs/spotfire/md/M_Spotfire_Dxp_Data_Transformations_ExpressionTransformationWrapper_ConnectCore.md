# ExpressionTransformationWrapperConnectCore Method

| ExpressionTransformationWrapperConnectCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Connects to theinputreader. A[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)can then be retrieved from the[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md).Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected override DataTransformationConnection ConnectCore( ImportContext importContext, DataRowReader input )
```

##### Parameters
importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.inputType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The input reader.
##### Return Value
Type:[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md)The connected transformation.
## Remarks

---
Implementors of this method typically do not need to explicitly implement the[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md)class but can instead use either the[CreateConnection(DataTransformationConnectionTransformationExecutor)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection.md)or the[CreateConnection(DataTransformationConnectionTransformationExecutor, IEnumerableObject)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection_1.md)method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExpressionTransformationWrapper Class](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)