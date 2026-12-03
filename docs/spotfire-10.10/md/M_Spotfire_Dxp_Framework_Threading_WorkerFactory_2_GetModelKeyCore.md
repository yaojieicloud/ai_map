# WorkerFactoryTWorker, TModelGetModelKeyCore Method

| WorkerFactoryTWorker, TModelGetModelKeyCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to provide your model key.

            This key normally maps to the properties you have to read

            from the document node in the worker.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkerFactoryTWorker, TModel Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkManagerCreateDispatcherTItem(WorkerFactory, DocumentNode, WorkDispatcherTItem)](M_Spotfire_Dxp_Framework_Threading_WorkManager_CreateDispatcher__1.md)[WorkerTModel, TItemDoWorkCore(TModel, TItem)](M_Spotfire_Dxp_Framework_Threading_Worker_2_DoWorkCore.md)