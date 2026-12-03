# ThreadingModel Class

| ThreadingModel Class | Spotfire 15.1 API Reference |
| --- | --- |
Specifies the threading model 
            for a Worker.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ThreadingThreadingModelNamespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)