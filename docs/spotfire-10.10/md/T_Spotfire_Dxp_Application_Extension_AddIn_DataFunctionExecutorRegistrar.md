# AddInDataFunctionExecutorRegistrar Class

| AddInDataFunctionExecutorRegistrar Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class is used when overriding the[RegisterDataFunctionExecutors(AddInDataFunctionExecutorRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataFunctionExecutors.md)method

            to register new data function executors.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInDataFunctionExecutorRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Register(TypeIdentifier, CustomDataFunctionExecutor)](M_Spotfire_Dxp_Application_Extension_AddIn_DataFunctionExecutorRegistrar_Register.md) | Registers a new function executor which will not show up in the manage functions dialog. |
|   | [Register(TypeIdentifier, CustomDataFunctionExecutor, FunctionDefinitionModelFactory)](M_Spotfire_Dxp_Application_Extension_AddIn_DataFunctionExecutorRegistrar_Register_1.md) | Registers a new function executor. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)