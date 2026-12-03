# CustomDataFunctionExecutor Class

| CustomDataFunctionExecutor Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Implement this class to provide a CustomDataFunctionExecutor that can be used to execute
            DataFunctions.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionCustomDataFunctionExecutorNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class CustomDataFunctionExecutor
```

The CustomDataFunctionExecutor type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomDataFunctionExecutor](M_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor__ctor.md) | Initializes a new instance of the CustomDataFunctionExecutor class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [ExecuteFunctionCore](M_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor_ExecuteFunctionCore.md) | Execute a function invocation. The executor is expected to add the output results to the invocation object. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetNameHandlingCore](M_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor_GetNameHandlingCore.md) | Gets the settings that defines how name handling should be performed by the function executor. |
|   | [GetPromptRequestsCore](M_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor_GetPromptRequestsCore.md) | Gets the prompt requests that can be constructed based on just the function definition metadata, without an actual function invocation. This is used during the data load phase, to be able to synchronously prompt for e.g. credentials before starting the asynchronous function execution. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
The implementations of this class has to make sure that the all data functions can be executed
            simultaneously on multiple threads.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)