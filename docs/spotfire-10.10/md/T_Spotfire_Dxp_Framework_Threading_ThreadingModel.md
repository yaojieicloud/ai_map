# ThreadingModel Class

| ThreadingModel Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Specifies the threading model 
            for a Worker.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ThreadingThreadingModelNamespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class ThreadingModel
```

The ThreadingModel type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateDedicatedThreadingModel](M_Spotfire_Dxp_Framework_Threading_ThreadingModel_CreateDedicatedThreadingModel.md) | Specifies that each worker instance should be initialized, run and disposed on a dedicated thread. |
|   | [CreateReentrantThreadingModel](M_Spotfire_Dxp_Framework_Threading_ThreadingModel_CreateReentrantThreadingModel.md) | Specifies that the Worker is reentrant. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)