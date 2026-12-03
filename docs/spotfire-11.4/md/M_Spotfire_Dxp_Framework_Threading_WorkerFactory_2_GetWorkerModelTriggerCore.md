# WorkerFactoryTWorker, TModelGetWorkerModelTriggerCore Method

| WorkerFactoryTWorker, TModelGetWorkerModelTriggerCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to provide a trigger that triggers 

            when the properties that the worker uses changes.

            The default implementation returns[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkerFactoryTWorker, TModel Class](T_Spotfire_Dxp_Framework_Threading_WorkerFactory_2.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)