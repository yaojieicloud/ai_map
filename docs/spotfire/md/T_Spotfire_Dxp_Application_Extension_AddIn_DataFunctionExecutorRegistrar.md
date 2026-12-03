# AddInDataFunctionExecutorRegistrar Class

| AddInDataFunctionExecutorRegistrar Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is used when overriding the[RegisterDataFunctionExecutors(AddInDataFunctionExecutorRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataFunctionExecutors.md)method

            to register new data function executors.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInDataFunctionExecutorRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataFunctionExecutorRegistrar
```

The AddInDataFunctionExecutorRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Register(TypeIdentifier, CustomDataFunctionExecutor)](M_Spotfire_Dxp_Application_Extension_AddIn_DataFunctionExecutorRegistrar_Register.md) | Registers a new function executor which will not show up in the manage functions dialog. |
|   | [Register(TypeIdentifier, CustomDataFunctionExecutor, FunctionDefinitionModelFactory)](M_Spotfire_Dxp_Application_Extension_AddIn_DataFunctionExecutorRegistrar_Register_1.md) | Registers a new function executor. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)