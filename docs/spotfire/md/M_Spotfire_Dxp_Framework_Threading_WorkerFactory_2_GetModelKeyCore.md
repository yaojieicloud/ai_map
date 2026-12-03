# WorkerFactoryTWorker, TModelGetModelKeyCore Method

| WorkerFactoryTWorker, TModelGetModelKeyCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to provide your model key.

            This key normally maps to the properties you have to read

            from the document node in the worker.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual Object GetModelKeyCore( TModel model )
```

##### Parameters
modelType:[TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)The model.
##### Return Value
Type:ObjectThe model key.
## Remarks

---
If there is no document node dependency in the 

            corresponding dispatcher (and hence neither in the work item), 

            this method will not be called.

            Allowed return types are:
- string
- int
- uint
- short
- ushort
- byte
- DateTime
- TimeSpan
- double
- flaot
- decimal
- long
- bool

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkerFactoryTWorker, TModel Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkManagerCreateDispatcherTItem(WorkerFactory, DocumentNode, WorkDispatcherTItem)](M_Spotfire_Dxp_Framework_Threading_WorkManager_CreateDispatcher__1.md)[WorkerTModel, TItemDoWorkCore(TModel, TItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoWorkCore.md)