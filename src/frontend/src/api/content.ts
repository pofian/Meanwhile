import { apiRequest } from "./client";

const API_URL = import.meta.env.VITE_CONTENT_API_URL;

export interface Post {
  id: string;
  community_id: string;
  author_id: string;
  title: string;
  content: string;
  created_at: string;
  updated_at: string;
}

export async function getPosts() {
  return apiRequest<Post[]>(`${API_URL}/posts`);
}

export async function getCommunityPosts(communityId: string) {
  const posts = await getPosts();

  return posts.filter(
    (post) => post.community_id === communityId,
  );
}

export async function createPost(
  communityId: string,
  title: string,
  content: string,
  authorId: string,
) {
  return apiRequest<Post>(`${API_URL}/posts`, {
    method: "POST",
    body: JSON.stringify({
      community_id: communityId,
      title,
      content,
      author_id: authorId,
    }),
  });
}