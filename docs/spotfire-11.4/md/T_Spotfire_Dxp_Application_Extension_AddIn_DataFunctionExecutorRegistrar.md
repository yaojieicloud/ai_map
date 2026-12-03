# AddInDataFunctionExecutorRegistrar Class

| AddInDataFunctionExecutorRegistrar Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This class is used when overriding the[RegisterDataFunctionExecutors(AddInDataFunctionExecutorRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataFunctionExecutors.md)method

            to register new data function executors.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInDataFunctionExecutorRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)