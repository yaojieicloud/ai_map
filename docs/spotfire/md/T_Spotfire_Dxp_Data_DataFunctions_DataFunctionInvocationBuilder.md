# DataFunctionInvocationBuilder Class

| DataFunctionInvocationBuilder Class | Spotfire 15.1 API Reference |
| --- | --- |
A builder that is used to create a[DataFunctionInvocation](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation.md)which is used as a transient

            object when executing the function defined by a[DataFunctionDefinition](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinition.md)using the[DataFunctionExecutorService](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExecutorService.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsDataFunctionInvocationBuilderNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataFunctionInvocationBuilder
```

The DataFunctionInvocationBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataFunctionInvocationBuilder(BuiltInDataFunction, ImportContext)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocationBuilder__ctor.md) | Initializes a new instance of the DataFunctionInvocationBuilder class. |
|   | [DataFunctionInvocationBuilder(DataFunctionDefinition, ImportContext)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocationBuilder__ctor_1.md) | Initializes a new instance of the DataFunctionInvocationBuilder class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddInput(String, DataRowReader)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocationBuilder_AddInput.md) | Add an input to the function invocation. |
|   | [AddInputT(String, DataValueT)](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocationBuilder_AddInput__1.md) | Add a scalar input to the function invocation. |
|   | [Build](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocationBuilder_Build.md) | Builds a function invocation. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)