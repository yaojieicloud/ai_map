# DataFunctionInvocation Class

| DataFunctionInvocation Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents an invocation of a data function.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataFunctionsDataFunctionInvocationNamespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataFunctionInvocation : IDisposable
```

The DataFunctionInvocation type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataFunctionDefinition](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_DataFunctionDefinition.md) | Gets the function definition. |
|   | [ImportContext](P_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_ImportContext.md) | Gets the import context. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddDisposable](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_AddDisposable.md) | Adds an item to the collection of things to dispose when the invocation is disposed. |
|   | [Dispose](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_Dispose.md) | Dispose the items that have been added with the AddDisposable(IDisposable) method. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetInput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_GetInput.md) | Get an input value. |
|   | [GetOutput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_GetOutput.md) | Get the output value. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasInput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_HasInput.md) | Gets a value indicating whether the input parameter exists or not. |
|   | [SetOutput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_SetOutput.md) | Set the output result. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetInput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_TryGetInput.md) | Try to get an input value. |
|   | [TryGetOutput](M_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation_TryGetOutput.md) | Try to get an output value. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)