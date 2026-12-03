# ExpressionTransformationWrapperConnectCore Method

| ExpressionTransformationWrapperConnectCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Connects to theinputreader. A[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)can then be retrieved from the[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md).Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExpressionTransformationWrapper Class](T_Spotfire_Dxp_Data_Transformations_ExpressionTransformationWrapper.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)