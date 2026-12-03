# WorkerFactoryTWorker, TModelGetWorkerModelTriggerCore Method

| WorkerFactoryTWorker, TModelGetWorkerModelTriggerCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to provide a trigger that triggers 

            when the properties that the worker uses changes.

            The default implementation returns[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual Trigger GetWorkerModelTriggerCore( TModel workerModel )
```

##### Parameters
workerModelType:[TModel](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)The worker model. Is nevernull.
##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)A trigger.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkerFactoryTWorker, TModel Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)