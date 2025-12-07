import React, { useEffect, useState } from "react";
import { ApiService } from "../../services/api.service";
import { Button } from "../../components/button/button";
import { Input } from "../../components/input/input";
import { Spinner } from "../../components/spinner/spinner";

interface Task {
  id: string;
  title: string;
  description: string;
}

export default function TasksPage(): React.ReactElement {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [editingTaskId, setEditingTaskId] = useState<string | null>(null);

  const fetchTasks = async () => {
    setLoading(true);
    const res = await ApiService.get<Task[]>("/tasks");
    setTasks(res);
    setLoading(false);
  };

  useEffect(() => {
    fetchTasks();
  }, []);

  const createOrUpdateTask = async () => {
    if (!title.trim()) return;

    if (editingTaskId) {
      await ApiService.put(`/tasks/${editingTaskId}`, { title, description });
    } else {
      await ApiService.post("/tasks", { title, description });
    }

    setTitle("");
    setDescription("");
    setEditingTaskId(null);
    fetchTasks();
  };

  const deleteTask = async (id: string) => {
    await ApiService.delete(`/tasks/${id}`);
    fetchTasks();
  };

  const startEdit = (task: Task) => {
    setEditingTaskId(task.id);
    setTitle(task.title);
    setDescription(task.description);
  };

  if (loading) return <Spinner />;

  return (
    <div className="p-4">
      <h2 className="text-xl font-medium mb-4">Task Manager</h2>

      <div className="flex gap-2 mb-4">
        <Input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Title" />
        <Input value={description} onChange={(e) => setDescription(e.target.value)} placeholder="Description" />
        <Button onClick={createOrUpdateTask}>
          {editingTaskId ? "Update" : "Create"}
        </Button>
      </div>

      <ul className="space-y-2">
        {tasks.map((task) => (
          <li key={task.id} className="p-3 border rounded flex justify-between items-center">
            <div>
              <p className="font-semibold">{task.title}</p>
              <p className="text-gray-500">{task.description}</p>
            </div>

            <div className="flex gap-2">
              <Button onClick={() => startEdit(task)}>Edit</Button>
              <Button onClick={() => deleteTask(task.id)} variant="danger">
                Delete
              </Button>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
}
